#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayEbppCommunityEntranceguarddataSyncModel(AlipayModel):
    community_short_name: Optional[str] = None
    dev_id: Optional[str] = None
    enter_error_message: Optional[str] = None
    enter_record_id: Optional[str] = None
    enter_result: Optional[str] = None
    enter_time: Optional[str] = None
    user_id_encrypt: Optional[str] = None
