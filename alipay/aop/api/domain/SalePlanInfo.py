#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class SalePlanInfo(AlipayModel):
    custom_price_desc: Optional[str] = None
    main_ps_id: Optional[str] = None
    price_desc: Optional[str] = None
    price_type: Optional[str] = None
    ps_id: Optional[str] = None
