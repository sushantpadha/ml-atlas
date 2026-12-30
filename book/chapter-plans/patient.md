---
title: "Patient and consistent teachers"
part: 5
tier: short
status: reviewed
map-parent: families
question: "What happens if the teacher sees a different crop?"
essence: "Teacher and student should see the same transformed image, because with independent crops the student's best output is the teacher's average over crops, whatever crop it is shown. With shared views every new crop is a new training input, and on ImageNet a ResNet-50 student kept improving up to 9600 epochs."
graph-edges:
  needs: [soft-labels, augmentation]
  coveredBy: [fitnets]
research:
  pack: false
  sources: [patient]
---

## Topics

- crop: Comparing functions at the same input
- consistent: The target under independent views (main result)
- mixup: Mixup as additional inputs
- patience: Training duration and evidence

## Left to other chapters

- augmentation: random transformations that keep the label
- soft-labels: matching a softened teacher distribution
- dino: showing teacher and student different crops on purpose
- families: the other signals a student can copy
