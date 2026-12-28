#!/bin/bash
set -eo pipefail

AUTHOR="aeonframework"

attempt=1
while [ $attempt -le 3 ]; do
  if gh api graphql -f query='
{
  search(query: "author:aeonframework is:pr sort:updated-desc", type: ISSUE, first: 60) {
    issueCount
    nodes {
      ... on PullRequest {
        number
        title
        state
        headRefName
        url
        createdAt
        updatedAt
        mergedAt
        closedAt
        repository { nameWithOwner }
        reviews(last: 3) { nodes { state submittedAt author { login } } }
        comments(last: 5) { totalCount nodes { createdAt author { login } } }
        commits(last: 1) { nodes { commit { author { email } committedDate } } }
      }
    }
  }
}' > .pr-tracker-scratch/raw.json 2>.pr-tracker-scratch/raw.err; then
    break
  fi
  echo "attempt $attempt failed:"
  cat .pr-tracker-scratch/raw.err
  attempt=$((attempt+1))
  sleep 3
done

wc -c .pr-tracker-scratch/raw.json
jq '.data.search.issueCount' .pr-tracker-scratch/raw.json
jq '.data.search.nodes | length' .pr-tracker-scratch/raw.json
