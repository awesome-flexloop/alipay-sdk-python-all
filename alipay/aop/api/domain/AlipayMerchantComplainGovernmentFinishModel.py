#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayMerchantComplainGovernmentFinishModel(AlipayModel):
    complain_event_id: Optional[str] = None
    finish_memo: Optional[str] = None
    government_agency: Optional[str] = None
