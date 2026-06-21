#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.MaintainOrderStatusExtParams import MaintainOrderStatusExtParams
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayEcoMycarMaintainOrderstatusUpdateModel(AlipayModel):
    ext_param: Optional[MaintainOrderStatusExtParams] = None
    industry_code: Optional[str] = None
    order_no: Optional[str] = None
    order_status: Optional[str] = None
    type: Optional[str] = None
