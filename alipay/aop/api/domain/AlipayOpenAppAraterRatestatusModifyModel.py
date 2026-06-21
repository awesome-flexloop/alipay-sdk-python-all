#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayOpenAppAraterRatestatusModifyModel(AlipayModel):
    ext_info: Optional[str] = None
    havana_id: Optional[str] = None
    pid: Optional[str] = None
    rate_biz_source: Optional[str] = None
    rate_id: Optional[str] = None
    rate_status: Optional[str] = None
    route_uid: Optional[str] = None
    trade_no: Optional[str] = None
