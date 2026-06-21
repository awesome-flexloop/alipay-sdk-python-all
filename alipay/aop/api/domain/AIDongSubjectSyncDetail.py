#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AIDongSubjectSyncDetail(AlipayModel):
    description: Optional[str] = None
    head_image: Optional[str] = None
    image: Optional[str] = None
    lesson_id_list: Optional[str] = None
    name: Optional[str] = None
    tag: Optional[str] = None
