#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayCommerceMedicalDialogueRatingSubmitModel(AlipayModel):
    biz_code: Optional[str] = None
    feed_back_list: Optional[str] = None
    open_id: Optional[str] = None
    org_id: Optional[str] = None
    out_user_id: Optional[str] = None
    outer_user_type: Optional[str] = None
    remark: Optional[str] = None
    score: Optional[str] = None
    session_id: Optional[str] = None
