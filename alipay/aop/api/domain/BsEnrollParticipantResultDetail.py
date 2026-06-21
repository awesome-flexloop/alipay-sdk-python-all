#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.BsEnrollParticipantAddress import BsEnrollParticipantAddress
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class BsEnrollParticipantResultDetail(AlipayModel):
    digital_poi_id: Optional[str] = None
    digital_poi_name: Optional[str] = None
    store_address: Optional[BsEnrollParticipantAddress] = None
