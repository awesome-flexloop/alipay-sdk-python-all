#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class PrescReview(AlipayModel):
    pharmacist_name: Optional[str] = None
    review_reject_note: Optional[str] = None
    review_status: Optional[str] = None
    review_time: Optional[str] = None
