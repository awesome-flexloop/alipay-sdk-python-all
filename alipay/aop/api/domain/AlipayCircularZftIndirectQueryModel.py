#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayCircularZftIndirectQueryModel(AlipayModel):
    binding_alipay_logon_id: Optional[str] = None
    relation_openid: Optional[str] = None
    relation_uid: Optional[str] = None
    scene_code: Optional[str] = None
