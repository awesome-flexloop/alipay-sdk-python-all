#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayBossFncGfsettleprodInvoiceQueryModel(AlipayModel):
    kp_no: Optional[str] = None
    seller_ip_role_ids: Optional[str] = None
