#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.AxfOrderMemoInfo import AxfOrderMemoInfo
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class OrderMemoDetail(AlipayModel):
    axf_order_memo_info: Optional[AxfOrderMemoInfo] = None
    operate_time: Optional[str] = None
    operate_type: Optional[str] = None
    operator: Optional[str] = None
