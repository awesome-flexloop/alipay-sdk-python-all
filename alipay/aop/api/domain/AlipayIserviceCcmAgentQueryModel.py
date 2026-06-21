#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayIserviceCcmAgentQueryModel(AlipayModel):
    answering_mode: Optional[str] = None
    ccs_instance_id: Optional[str] = None
    chat_ext_group_ids: Optional[str] = None
    chat_group_ids: Optional[str] = None
    chat_level_ids: Optional[str] = None
    email: Optional[str] = None
    hotline_group_ids: Optional[str] = None
    page_num: Optional[str] = None
    page_size: Optional[str] = None
    real_name: Optional[str] = None
    role_ids: Optional[str] = None
