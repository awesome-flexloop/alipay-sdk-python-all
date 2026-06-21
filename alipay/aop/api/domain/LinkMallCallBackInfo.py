#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class LinkMallCallBackInfo(AlipayModel):
    action: Optional[str] = None
    bizid: Optional[str] = None
    extinfo: Optional[str] = None
    lmuserid: Optional[str] = None
    promotionid: Optional[str] = None
    promotioninstanceid: Optional[str] = None
    taobaoid: Optional[str] = None
    time_stamp: Optional[str] = None
