#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class ComplaintProcessorResponse(AlipayModel):
    card_id: Optional[str] = None
    complaint_id: Optional[str] = None
    complaint_status: Optional[str] = None
    complaint_type: Optional[str] = None
    content: Optional[str] = None
    create_time: Optional[str] = None
    image_url_list: Optional[str] = None
    merchant_name: Optional[str] = None
    merchant_pid: Optional[str] = None
    operator: Optional[str] = None
    reply_content: Optional[str] = None
