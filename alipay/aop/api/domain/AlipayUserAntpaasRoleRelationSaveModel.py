#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayUserAntpaasRoleRelationSaveModel(AlipayModel):
    alipay_user_id: Optional[str] = None
    alipay_user_occupied_auto_delete: Optional[str] = None
    ext_info: Optional[str] = None
    op_type: Optional[str] = None
    user_id: Optional[str] = None
    user_occupied_auto_delete: Optional[str] = None
    user_source: Optional[str] = None
