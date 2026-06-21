#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayContentLiveCommentSyncModel(AlipayModel):
    alipay_live_id: Optional[str] = None
    alipay_target_id: Optional[str] = None
    comment_text: Optional[str] = None
    commenter_name: Optional[str] = None
    commenter_role: Optional[str] = None
    out_comment_id: Optional[str] = None
    out_live_id: Optional[str] = None
    out_user_identity: Optional[str] = None
    scene: Optional[str] = None
    tail_link_url: Optional[str] = None
    visible_scope: Optional[str] = None
