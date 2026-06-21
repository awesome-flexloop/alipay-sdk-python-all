#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.Diagnosis import Diagnosis
from alipay.aop.api.domain.DialogueProcess import DialogueProcess
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayInsSceneHealthPrescriptionCheckModel(AlipayModel):
    ant_ser_contract_no: Optional[str] = None
    diagnosis: Optional[Diagnosis] = None
    dialogue_process: Optional[List[DialogueProcess]] = None
    doctor_id: Optional[str] = None
    doctor_name: Optional[str] = None
