#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayInsSceneHealthSymptomQueryModel(AlipayModel):
    ant_ser_contract_no: Optional[str] = None
    symptom_search_keyword: Optional[str] = None
