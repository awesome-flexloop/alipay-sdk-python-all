#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.IndrISVReceiptApplyDTO import IndrISVReceiptApplyDTO
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayOverseasOpenIndrreceiptApplyModel(AlipayModel):
    apply_receipt_list: Optional[List[IndrISVReceiptApplyDTO]] = None
    scene_type: Optional[str] = None
