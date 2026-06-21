#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class InsClaimReporterDTO(AlipayModel):
    reporter_id_card_no: Optional[str] = None
    reporter_name: Optional[str] = None
    reporter_uid: Optional[str] = None
