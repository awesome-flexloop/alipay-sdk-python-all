#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayMerchantComplainGovernmentSubmitModel(AlipayModel):
    complain_event_id: Optional[str] = None
    feedback_code: Optional[str] = None
    feedback_content: Optional[str] = None
    feedback_images: Optional[str] = None
    operator: Optional[str] = None
