#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayCommerceTransportEtcApplyorderConsultModel(AlipayModel):
    biz_agreement_no: Optional[str] = None
    consult_scene: Optional[str] = None
