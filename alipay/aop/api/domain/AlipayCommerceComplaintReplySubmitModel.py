#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayCommerceComplaintReplySubmitModel(AlipayModel):
    complaint_id: Optional[str] = None
    merchant_pid: Optional[str] = None
    reply_content: Optional[str] = None
