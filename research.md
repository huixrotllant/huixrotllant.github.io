---
layout: default
title: Research
---

<style>
.page-header {
  color: #000;
  text-align: center;
  background-image: url("./images/header.jpg");
  background-repeat: no-repeat;
  background-size: cover;
  margin: 0 auto;
}
.btn {
  color: #000;
  border-color: #000;
  background-color: #fff;
}
.btn:hover {
  color: #000;
  text-decoration: none;
  border-color: #000;
  background-color: #7c940ea1;
}

/* Research banner */
.research-banner {
  border-left: 5px solid #7c940e;
  background-color: #f4f7e8;
  padding: 1.2em 1.5em;
  margin: 0 0 2em 0;
  border-radius: 4px;
}
.research-banner h1 {
  margin-top: 0;
  border-bottom: none;
}
.research-banner p {
  font-size: 1.1em;
  margin-bottom: 0;
}

/* Theme rows */
.theme td { vertical-align: middle; border: none; }
.theme img { border-radius: 4px; width: 200px; }
</style>

<div class="research-banner">
  <h1>Photochemistry beyond the isolated molecule</h1>
  <p>
    Most light-driven reactions take place in solution, in proteins or at
    interfaces, not in isolated molecules. We develop quantum-chemical and
    multiscale methods to understand how the environment shapes what a molecule
    does after it absorbs light, and to predict it before the experiment.
  </p>
</div>

<h2>Excited states at scale</h2>
<table class="theme">
<tr>
  <td width="25%"><center><img src="./images/qmmm.png" alt="QM/MM"/></center></td>
  <td>
    To follow a photoreaction in a realistic environment, the excited states must
    be both accurate and cheap. We develop spin-flip methods (MRSF-TDDFT and its
    tight-binding version), polarizable and periodic QM/MM, and machine-learning
    models, so that excited-state dynamics can run in large systems and over
    long times.
  </td>
</tr>
</table>

<h2>Photochemistry in condensed phase</h2>
<table class="theme">
<tr>
  <td width="25%"><center><img src="./images/dynamics.png" alt="Excited-state dynamics"/></center></td>
  <td>
    Absorbing a photon puts a molecule far from equilibrium, and its surroundings
    take part in what happens next. We simulate the nonadiabatic dynamics of
    chromophores in solvents and proteins (nucleobases, aromatic ketones, heme
    proteins) to understand how the environment exchanges energy with the
    excited molecule and changes the outcome of the reaction.
  </td>
</tr>
</table>

<h2>Theory for ultrafast experiments</h2>
<table class="theme">
<tr>
  <td width="25%"><center><img src="./images/xray.png" alt="X-ray spectroscopy"/></center></td>
  <td>
    Theory is most useful when it can be tested. Together with experimental
    groups, we compute observables for time-resolved optical and X-ray
    spectroscopies, including at X-ray free-electron lasers, and make
    predictions before the measurement.
  </td>
</tr>
</table>
