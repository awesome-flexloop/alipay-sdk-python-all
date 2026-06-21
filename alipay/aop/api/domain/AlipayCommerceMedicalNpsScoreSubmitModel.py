#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayCommerceMedicalNpsScoreSubmitModel(AlipayModel):
    biz_code: Optional[str] = None
    chat_id: Optional[str] = None
    ext_info: Optional[str] = None
    feed_back_list: Optional[str] = None
    open_id: Optional[str] = None
    org_id: Optional[str] = None
    org_name: Optional[str] = None
    out_user_id: Optional[str] = None
    rating_type: Optional[str] = None
    remark: Optional[str] = None
    scene_code: Optional[str] = None
    score: Optional[str] = None
    session_id: Optional[str] = None
