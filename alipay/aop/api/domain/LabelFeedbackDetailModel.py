#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class LabelFeedbackDetailModel(AlipayModel):
    action_content: Optional[str] = None
    action_count: Optional[str] = None
    action_date: Optional[str] = None
    action_type: Optional[str] = None
    count_type: Optional[str] = None
    ep_cert_no: Optional[str] = None
