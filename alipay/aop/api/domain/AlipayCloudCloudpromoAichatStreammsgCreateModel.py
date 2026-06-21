#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayCloudCloudpromoAichatStreammsgCreateModel(AlipayModel):
    biz_trans_data: Optional[str] = None
    chat_type: Optional[str] = None
    customer_id: Optional[str] = None
    question: Optional[str] = None
    request_id: Optional[str] = None
    retry: Optional[str] = None
    scene_id: Optional[str] = None
    session_id: Optional[str] = None
    source_id: Optional[str] = None
