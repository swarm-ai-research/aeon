#!/bin/bash
# Pipe GraphQL raw to this to dump compact bucket analysis.
# Usage: ./.pr-tracker-tmp/analyze.sh < raw.json
jq -r '
  .data.search.nodes
  | map({
      number,
      title,
      state,
      headRefName,
      url,
      createdAt,
      updatedAt,
      mergedAt,
      closedAt,
      repo: .repository.nameWithOwner,
      lastReview: (.reviews.nodes | map({state, submittedAt, login: .author.login}) | last // {}),
      lastReviews: (.reviews.nodes | map({state, submittedAt, login: .author.login})),
      commentCount: .comments.totalCount,
      lastComments: (.comments.nodes | map({createdAt, login: .author.login})),
      commitEmail: ((.commits.nodes[0].commit.author.email) // "")
    })
  | .[]
  | "\(.state)\t\(.repo)\t#\(.number)\t\(.headRefName)\t\(.createdAt)\t\(.updatedAt)\t\(.mergedAt // "-")\t\(.closedAt // "-")\t\(.commentCount)\tLR:\(.lastReview.state // "none") by \(.lastReview.login // "-") at \(.lastReview.submittedAt // "-")\tLC:\((.lastComments | last // {}).login // "-") at \((.lastComments | last // {}).createdAt // "-")\tEMAIL:\(.commitEmail)\tTITLE:\(.title)"
'
