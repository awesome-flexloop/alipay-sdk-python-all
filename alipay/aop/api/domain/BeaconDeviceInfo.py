#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.BeaconTemplate import BeaconTemplate
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class BeaconDeviceInfo(AlipayModel):
    actiontype: Optional[str] = None
    inuse: Optional[str] = None
    remark: Optional[str] = None
    sn: Optional[str] = None
    template: Optional[BeaconTemplate] = None
    uuid: Optional[str] = None
