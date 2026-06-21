#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class ItemPackageInstance(AlipayModel):
    commodity_code: Optional[str] = None
    commodity_name: Optional[str] = None
    end_time: Optional[str] = None
    spec_code: Optional[str] = None
    spec_instance_id: Optional[str] = None
    spec_name: Optional[str] = None
    start_time: Optional[str] = None
