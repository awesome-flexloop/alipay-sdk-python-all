#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class KoubeiRetailWmsInboundorderQueryModel(AlipayModel):
    inbound_order_id: Optional[str] = None
    need_detail: Optional[str] = None
    out_biz_no: Optional[str] = None
