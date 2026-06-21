#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayEcoMycarRentcarUserdropoffSyncModel(AlipayModel):
    actual_drop_off_time: Optional[str] = None
    driving_distance: Optional[str] = None
    open_id: Optional[str] = None
    out_order_no: Optional[str] = None
    user_id: Optional[str] = None
