#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class ZhimaCreditEpBasicinfoAlterSubscribeModel(AlipayModel):
    ep_cert_no: Optional[str] = None
    listen_group_id: Optional[str] = None
    product_code: Optional[str] = None
