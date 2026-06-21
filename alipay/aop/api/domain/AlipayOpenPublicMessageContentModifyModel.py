#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayOpenPublicMessageContentModifyModel(AlipayModel):
    benefit: Optional[str] = None
    content: Optional[str] = None
    content_id: Optional[str] = None
    could_comment: Optional[str] = None
    cover: Optional[str] = None
    ctype: Optional[str] = None
    ext_tags: Optional[str] = None
    login_ids: Optional[str] = None
    title: Optional[str] = None
