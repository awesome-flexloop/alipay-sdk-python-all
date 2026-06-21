#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.FengdieActivityPage import FengdieActivityPage
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class FengdieActivity(AlipayModel):
    id: Optional[str] = None
    is_online: Optional[str] = None
    name: Optional[str] = None
    nick_name: Optional[str] = None
    offline_time: Optional[str] = None
    page: Optional[List[FengdieActivityPage]] = None
    publish_time: Optional[str] = None
    status: Optional[str] = None
    template_id: Optional[str] = None
    title: Optional[str] = None
