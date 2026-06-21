#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayCommerceMedicalHdfCommentSyncModel(AlipayModel):
    alipay_live_id: Optional[str] = None
    comment_source: Optional[str] = None
    comment_text: Optional[str] = None
    commenter_name: Optional[str] = None
    commenter_role: Optional[str] = None
    out_comment_id: Optional[str] = None
    out_live_id: Optional[str] = None
    out_user_encode_id: Optional[str] = None
