#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class Complaint(AlipayModel):
    card_id: Optional[str] = None
    complaint_id: Optional[str] = None
    complaint_name: Optional[str] = None
    complaint_phone: Optional[str] = None
    complaint_status: Optional[str] = None
    complaint_type: Optional[str] = None
    content: Optional[str] = None
    create_time: Optional[str] = None
    image_url_list: Optional[str] = None
    isv_reply_url: Optional[str] = None
    merchant_reply_url: Optional[str] = None
    reply_content: Optional[str] = None
