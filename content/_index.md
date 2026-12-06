---
# Leave the homepage title empty to use the site title
title: ''
summary: ''
date: 2022-03-30
type: landing

sections:
  - block: resume-biography-3
    content:
      username: chun-shen
      text: ''
      button:
        text: Download CV
        url: cv/CV_ChunSHEN.pdf
      headings:
        about: ''
        education: ''
        interests: 'Research Interests'
    design:
      background:
        gradient_mesh:
          enable: true
      name:
        size: md
      avatar:
        size: medium
        shape: circle

  - block: markdown
    id: research
    content:
      title: 'Research'
      subtitle: ''
      text: |-
        I welcome students at all levels who are interested in doing research in high energy nuclear theory,
        in particular related to topics of relativistic heavy-ion collisions (relativistic hydrodynamics,
        jet energy loss and medium response, hadron interactions, and critical point phenomena).

        ### Event generators for relativistic heavy-ion collisions

        - [iEBE-MUSIC](https://github.com/chunshen1987/iEBE-MUSIC)
        - [iEBE-VISHNU](https://u.osu.edu/vishnu/)
        - [MUSIC](http://www.physics.mcgill.ca/music/)
        - [JET/X-SCAPE](https://github.com/JETSCAPE/JETSCAPE)

        <div class="grid grid-cols-1 md:grid-cols-2 gap-6 items-center not-prose my-6">
          <a href="https://u.osu.edu/vishnu/"><img src="img/little_bang.jpeg" alt="iEBE-VISHNU: the little bang" class="w-full rounded-lg"></a>
          <a href="http://www.physics.mcgill.ca/music/"><img src="img/MUSIC.png" alt="MUSIC hydrodynamics" class="w-full rounded-lg"></a>
        </div>

        ### Topical collaborations

        <div class="grid grid-cols-2 gap-8 items-center not-prose my-6">
          <a href="https://www.bnl.gov/physics/best/"><img src="img/BEST_Logo.png" alt="BEST Collaboration" class="w-4/5 mx-auto"></a>
          <a href="http://jetscape.wayne.edu"><img src="img/JETSCAPE_logo.png" alt="JETSCAPE Collaboration" class="w-1/2 mx-auto"></a>
        </div>
    design:
      columns: '1'

  - block: collection
    id: papers
    content:
      title: Highlighted Publications
      filters:
        folders:
          - publications
        featured_only: true
    design:
      view: article-grid
      columns: 3
      show_read_time: false

  - block: collection
    content:
      title: Recent Publications
      text: ''
      count: 8
      filters:
        folders:
          - publications
        exclude_featured: false
      archive:
        enable: true
        text: See all publications
        link: publications/
    design:
      view: citation

  - block: collection
    id: news
    content:
      title: Recent News
      count: 6
      filters:
        folders:
          - news
      order: desc
      archive:
        enable: true
        text: See all news
        link: news/
    design:
      view: article-grid
      columns: 3
      show_read_time: false
---
