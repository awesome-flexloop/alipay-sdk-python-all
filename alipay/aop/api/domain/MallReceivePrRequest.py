#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.MallFile import MallFile
from alipay.aop.api.domain.PunchoutOrderItem import PunchoutOrderItem
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class MallReceivePrRequest(AlipayModel):
    app_code: Optional[str] = None
    fix_user_id: Optional[str] = None
    mall_files: Optional[List[MallFile]] = None
    order_items: Optional[List[PunchoutOrderItem]] = None
    out_pur_req_id: Optional[str] = None
    pur_req_id: Optional[str] = None
