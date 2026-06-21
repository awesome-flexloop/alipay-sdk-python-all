#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.Dialogue import Dialogue
from alipay.aop.api.domain.DialogueParam import DialogueParam
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayFincoreComplianceRcsmartQtdialogueCheckModel(AlipayModel):
    app_name: Optional[str] = None
    app_token: Optional[str] = None
    biz_code: Optional[str] = None
    dialogue_param: Optional[DialogueParam] = None
    dialogues: Optional[List[Dialogue]] = None
    scene_code: Optional[str] = None
