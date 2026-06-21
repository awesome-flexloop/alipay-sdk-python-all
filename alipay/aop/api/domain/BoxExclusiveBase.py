#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.BoxOrderStatusInfo import BoxOrderStatusInfo
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class BoxExclusiveBase(AlipayModel):
    base_order_info: Optional[BoxOrderStatusInfo] = None
    brand_name: Optional[str] = None
    desc: Optional[str] = None
    main_id: Optional[str] = None
    main_type: Optional[str] = None
    material_type: Optional[str] = None
    material_url: Optional[str] = None
    pid: Optional[str] = None
