#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class IsvSubMerchantOrderVO(AlipayModel):
    m_order_id: Optional[str] = None
    sub_order_status: Optional[str] = None
    sub_order_type: Optional[str] = None
