#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.ExtInfoMap import ExtInfoMap
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayUserGamecenterEventSubmitModel(AlipayModel):
    alipay_user_id: Optional[str] = None
    event_finish_channel: Optional[str] = None
    event_finish_date: Optional[str] = None
    event_id: Optional[str] = None
    open_id: Optional[str] = None
    out_biz_no: Optional[str] = None
    property_map: Optional[List[ExtInfoMap]] = None
