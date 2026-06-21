#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayOpenMiniMiniappFavoriteextDeleteModel(AlipayModel):
    biz_type: Optional[str] = None
    extend_info: Optional[str] = None
    mini_app_id: Optional[str] = None
    open_id: Optional[str] = None
    principal_biz_type: Optional[str] = None
    principal_ids: Optional[str] = None
    principal_type: Optional[str] = None
    user_id: Optional[str] = None
