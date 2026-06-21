#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayContentLiveLiveroomCommentsbannedModifyModel(AlipayModel):
    alipay_live_id: Optional[str] = None
    alipay_public_id: Optional[str] = None
    operate_object_public_id: Optional[str] = None
    operate_type: Optional[str] = None
