#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayCommerceMedicalHomedoctorMessageCreateModel(AlipayModel):
    message_batch_no: Optional[str] = None
    message_biz_type: Optional[str] = None
    message_content: Optional[str] = None
    message_content_digest: Optional[str] = None
    message_content_icon: Optional[str] = None
    message_content_picture: Optional[str] = None
    message_content_url: Optional[str] = None
    message_sender: Optional[str] = None
    message_template_type: Optional[str] = None
    open_id_text: Optional[str] = None
