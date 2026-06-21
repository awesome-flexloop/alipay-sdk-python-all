#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayUserAntpaasRoleDeleteModel(AlipayModel):
    biz_scene: Optional[str] = None
    ip_role_id: Optional[str] = None
    join_rel_role_biz_platform: Optional[str] = None
    operator_id: Optional[str] = None
    rel_biz_typ: Optional[str] = None
