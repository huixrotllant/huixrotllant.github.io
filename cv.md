---
layout: default
title: CV
---

<script>

function speakName() {
  if (!("speechSynthesis" in window)) {
    return;
  }

  window.speechSynthesis.cancel();

  const utterance = new SpeechSynthesisUtterance(
    "Miquel Huix Rotllant"
  );

  utterance.lang = "ca-ES";
  utterance.rate = 0.9;

  window.speechSynthesis.speak(utterance);
}

  </script>

<div class="cv">
    
    <!-- LEFT COLUMN: Profile Graphic & Contact Core -->
    <aside class="cv-sidebar">
      <img src="/images/people/miquel.png" alt="Miquel Huix-Rotllant">
      
      <h2 class="cv-name">Miquel Huix-Rotllant</h2>
      <button class="speaker-btn" onclick="speakName()" aria-label="Listen to pronunciation" title="Click to hear pronunciation">
    <svg viewBox="0 0 24 24" width="14" height="14" fill="currentColor"><path d="M3 9v6h4l5 5V4L7 9H3zm13.5 3c0-1.77-1.02-3.25-2.5-3.93v7.86c1.48-.68 2.5-2.16 2.5-3.93zm-2.5-7.43v1.54c2.61.71 4.5 3.1 4.5 5.89s-1.89 5.18-4.5 5.89v1.54c3.46-.76 6-3.81 6-7.43s-2.54-6.67-6-7.43z"/></svg>
    <span class="ipa-text">/Mikɛl Uʃ-Rutʎan/</span>
      </button>
      <div class="subtitle">Computational Photochemistry &amp; Excited-State Dynamics</div>
      
      <div class="contact-links">
        <b>Email</b><a href="mailto:miquel.huix-rotllant@cnrs.fr">miquel.huix-rotllant<wbr>@cnrs.fr</a>
        <b>Website</b><a href="https://huixrotllant.github.io">huixrotllant.github.io</a>
        <b>ORCID</b> <a href="https://orcid.org/0000-0002-2131-7328">0000-0002-2131-7328</a>
      </div>
    </aside>

    <!-- RIGHT COLUMN: Main Academic & Professional Chronicle -->
    <div class="cv-main">

    <!-- SUMMARY -->
      <section>
        <h2>Summary</h2>

        <div class="executive-summary" itemprop="description">
          <p class="item-desc">
Following my PhD in Theoretical Chemistry from Université Grenoble (2012) focused on developing double excitations for TDDFT, I defended my Habilitation (HDR) in 2025 at Aix-Marseille University on the modeling of photochemistry in the condensed phase. I am a permanent CNRS Research Fellow since 2015 at Aix-Marseille University, currently serving as the Head of the Light and Radicals strategic research axis at the Institut de Chimie Radicalaire. I currently lead the Theoretical Chemistry division of the national French XFEL network as well as the South-East hub of the French Theoretical Chemistry network (Thémosia). I have authored over 70 peer-reviewed publications, blending electronic structure developments, multi-scale modeling, and spectroscopy with applications spanning from gas-phase molecules to complex photoactive proteins.
  </p>
        </div>
      </section>
      
      <!-- EXPERIENCE -->
      <section>
        <h2>Current Position</h2>

        <div class="item">
          <div class="item-header">
            <div class="item-title">CNRS Research Fellow</div>
            <div class="item-meta">2015 — Present</div>
          </div>
          <div class="item-sub">Huix-Rotllant Research Group</div>
          <p class="item-desc">
            Investigating the photochemistry of molecular systems in complex environments. Developing theoretical architectures for non-adiabatic dynamics and multi-scale QM/MM platforms.
          </p>
        </div>
        
      </section>

      
      <!-- FUNDING -->

<!-- FUNDING -->
<section>
  <h2>Ongoing Grants</h2>

  <div class="item">
    <div class="item-header">
      <div class="item-title">ANR PRCi TAKTIC</div>
      <div class="item-meta">2027–2030</div>
    </div>
    <div class="item-sub">Role: Scientific Coordinator</div>
    <p class="item-desc">
      Title: Triplet States of Aromatic Ketones: Decoding Vibronic Mechanisms in Singlet-Triplet Intersystem Crossing.
    </p>
  </div>

  <div class="item">
    <div class="item-header">
      <div class="item-title">PHC STAR</div>
      <div class="item-meta">2027–2029</div>
    </div>
    <div class="item-sub">Role: Coordinator</div>
    <p class="item-desc">
      Title: Development of new methods for multi-scale modeling.
    </p>
  </div>

  <div class="item">
    <div class="item-header">
      <div class="item-title">ANR PRC CASPI</div>
      <div class="item-meta">2026–2029</div>
    </div>
    <div class="item-sub">Role: Participant</div>
    <p class="item-desc">
      Title: Development of NHC organocatalysts for extreme photoreduction.
    </p>
  </div>

  <div class="item">
    <div class="item-header">
      <div class="item-title">
        ANR PRCi Femto-Switch
        (<a href="https://anr.fr/Project-ANR-24-CE92-0043"
            target="_blank" rel="noopener noreferrer">ANR-24-CE92-0043</a>)
      </div>
      <div class="item-meta">2025–2028</div>
    </div>
    <div class="item-sub">Role: Partner</div>
    <p class="item-desc">
      Title: A Combined Theoretical and Experimental Study of Ultrafast
      Bio-mimetic Photo-switches – Towards Rational Design Principles.
    </p>
  </div>

  <h2>Past Grants</h2>

  <div class="item">
    <div class="item-header">
      <div class="item-title">
        ANR PRC MAPPLE
        (<a href="https://anr.fr/Project-ANR-22-CE29-0014"
            target="_blank" rel="noopener noreferrer">ANR-22-CE29-0014</a>)
      </div>
      <div class="item-meta">2022–2026</div>
    </div>
    <div class="item-sub">Role: Partner</div>
    <p class="item-desc">
      Title: MAssively Parallelized Polarizable Linear-scaling QM/MM
      for Enzymatic Catalysis.
    </p>
  </div>

  <div class="item">
    <div class="item-header">
      <div class="item-title">
        ANR PRCi ULTRArchea
        (<a href="https://anr.fr/Project-ANR-21-CE11-0029"
            target="_blank" rel="noopener noreferrer">ANR-21-CE11-0029</a>)
      </div>
      <div class="item-meta">2021–2026</div>
    </div>
    <div class="item-sub">Role: Participant</div>
    <p class="item-desc">
      Title: Ultrafast structural dynamics of Archaerhodopsin-3
      in its fluorescent state.
    </p>
  </div>

  <div class="item">
    <div class="item-header">
      <div class="item-title">
        ANR PRCi MULTICROSS
        (<a href="https://anr.fr/Project-ANR-19-CE29-0018"
            target="_blank" rel="noopener noreferrer">ANR-19-CE29-0018</a>)
      </div>
      <div class="item-meta">2019–2023</div>
    </div>
    <div class="item-sub">Role: Partner</div>
    <p class="item-desc">
      Title: Multiple trajectories towards excited states.
    </p>
  </div>

  <div class="item">
    <div class="item-header">
      <div class="item-title">PHC STAR</div>
      <div class="item-meta">2019–2021</div>
    </div>
    <div class="item-sub">Role: Coordinator</div>
    <p class="item-desc">
      Title: Development of new DFT methods for excited states.
    </p>
  </div>

  <div class="item">
    <div class="item-header">
      <div class="item-title">
        ANR PRCi BIOMAGNET
        (<a href="https://anr.fr/Project-ANR-16-CE29-0008"
            target="_blank" rel="noopener noreferrer">ANR-16-CE29-0008</a>)
      </div>
      <div class="item-meta">2016–2020</div>
    </div>
    <div class="item-sub">Role: Coordinator</div>
    <p class="item-desc">
      Title: On the quest of a biological compass: magnetic field
      effects on the cryptochrome protein.
    </p>
  </div>
</section>
      
      <!-- EDUCATION -->
      <section>
        <h2>Education</h2>

        <div class="item">
          <div class="item-header">
            <div class="item-title">Habilitation to supervise research</div>
            <div class="item-meta">2025</div>
          </div>
          <div class="item-sub">Aix-Marseille University (France)</div>
          <p class="item-desc">
            Thesis: Energy dissipation in photoactive molecular systems: from gas to condensed phase
          </p>
        </div>

        <div class="item">
          <div class="item-header">
            <div class="item-title">PhD Theoretical Chemistry</div>
            <div class="item-meta">2008-2011</div>
          </div>
          <div class="item-sub">Université de Grenoble (France)</div>
           <div class="item-sub"><b>Advisor:</b> Mark E. Casida</div>
          <p class="item-desc">
            Thesis: Improved correlation kernels for linear-response time-dependent density-functional theory
          </p>
        </div>

        <div class="item">
          <div class="item-header">
            <div class="item-title">Master Theoretical Chemistry</div>
            <div class="item-meta">2006-2008</div>
          </div>
          <div class="item-sub">Universitat Rovira i Virgili (Catalonia)</div>
        </div>

        
        <div class="item">
          <div class="item-header">
            <div class="item-title">Bachelor Chemistry</div>
            <div class="item-meta">2002-2006</div>
          </div>
          <div class="item-sub">Universitat de Girona (Catalonia)</div>
        </div>

        
      </section>
    </div>
  </div>
