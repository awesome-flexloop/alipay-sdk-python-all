#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.BsEnrollParticipantAddress import BsEnrollParticipantAddress
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class BsEnrollParticipantExtInfo(AlipayModel):
    out_store_address: Optional[BsEnrollParticipantAddress] = None
    out_store_name: Optional[str] = None
