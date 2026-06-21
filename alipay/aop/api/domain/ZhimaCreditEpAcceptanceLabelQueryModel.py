#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class ZhimaCreditEpAcceptanceLabelQueryModel(AlipayModel):
    ep_cert_no: Optional[str] = None
    scene_code: Optional[str] = None
    show_flag: Optional[str] = None
