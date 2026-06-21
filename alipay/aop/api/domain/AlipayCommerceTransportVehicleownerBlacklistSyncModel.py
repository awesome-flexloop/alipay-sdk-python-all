#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayCommerceTransportVehicleownerBlacklistSyncModel(AlipayModel):
    agreement_no: Optional[str] = None
    plate_color: Optional[str] = None
    plate_no: Optional[str] = None
    source: Optional[str] = None
    status_opt: Optional[str] = None
    status_opt_time: Optional[str] = None
    status_reason: Optional[str] = None
    status_reason_code: Optional[str] = None
