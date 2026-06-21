#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.ZftDefaultSettleRule import ZftDefaultSettleRule
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayCircularZftIndirectModifyModel(AlipayModel):
    default_settle_rule: Optional[ZftDefaultSettleRule] = None
    relation_openid: Optional[str] = None
    relation_uid: Optional[str] = None
    scene_code: Optional[str] = None
