#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.BsEnrollParticipantExtInfo import BsEnrollParticipantExtInfo
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class BsEnrollNewParticipant(AlipayModel):
    ext_info: Optional[BsEnrollParticipantExtInfo] = None
    out_merchant_no: Optional[str] = None
    type: Optional[str] = None
    value: Optional[str] = None
