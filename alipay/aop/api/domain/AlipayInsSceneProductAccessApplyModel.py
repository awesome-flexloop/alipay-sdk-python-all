#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.InsPerson import InsPerson
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayInsSceneProductAccessApplyModel(AlipayModel):
    applicant: Optional[InsPerson] = None
    out_biz_no: Optional[str] = None
    prod_code: Optional[str] = None
    source: Optional[str] = None
