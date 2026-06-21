#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayCloudCloudpromoMallRenfundorderConsultModel(AlipayModel):
    biz_claim_type: Optional[str] = None
    goods_status: Optional[str] = None
    order_line_id: Optional[str] = None
