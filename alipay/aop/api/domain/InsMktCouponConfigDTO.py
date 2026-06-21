#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class InsMktCouponConfigDTO(AlipayModel):
    coupon_conf_id: Optional[str] = None
    coupon_type: Optional[str] = None
    coupon_value: Optional[str] = None
    use_end_time: Optional[str] = None
    use_rule: Optional[str] = None
    use_start_time: Optional[str] = None
