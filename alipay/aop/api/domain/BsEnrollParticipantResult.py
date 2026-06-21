#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.BsEnrollParticipantResultDetail import BsEnrollParticipantResultDetail
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class BsEnrollParticipantResult(AlipayModel):
    enroll_result: Optional[str] = None
    enroll_result_detail: Optional[BsEnrollParticipantResultDetail] = None
    fail_code: Optional[str] = None
    fail_reason: Optional[str] = None
    value: Optional[str] = None
