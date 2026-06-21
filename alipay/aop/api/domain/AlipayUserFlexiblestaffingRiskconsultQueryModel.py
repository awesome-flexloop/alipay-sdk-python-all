#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.PariticipantDTO import PariticipantDTO
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayUserFlexiblestaffingRiskconsultQueryModel(AlipayModel):
    biz_scene: Optional[str] = None
    consult_party: Optional[PariticipantDTO] = None
    enterprise_name: Optional[str] = None
    out_biz_no: Optional[str] = None
    product_code: Optional[str] = None
