#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayOverseasOpenIndraccountCreateModel(AlipayModel):
    beneficiary_detail: Optional[str] = None
    beneficiary_receipt_method: Optional[str] = None
    request_id: Optional[str] = None
    scene_type: Optional[str] = None
