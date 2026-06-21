#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayOpenMiniInnerversionCustomgrayModifyModel(AlipayModel):
    action_type: Optional[str] = None
    app_origin: Optional[str] = None
    bundle_id: Optional[str] = None
    group_id: Optional[str] = None
    member_id: Optional[str] = None
    name: Optional[str] = None
    open_ids: Optional[str] = None
    user_ids: Optional[str] = None
