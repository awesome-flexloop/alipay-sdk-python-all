#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AnttechNftTransferApplyModel(AlipayModel):
    channel_tenant: Optional[str] = None
    id_no: Optional[str] = None
    id_type: Optional[str] = None
    open_id: Optional[str] = None
    order_no: Optional[str] = None
    price_cent: Optional[str] = None
    req_msg_id: Optional[str] = None
    sku_id: Optional[str] = None
