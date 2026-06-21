#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayIserviceIsresourceUserpermissiongrantModifyModel(AlipayModel):
    clv_skill_group_ids: Optional[str] = None
    clv_user_id: Optional[str] = None
    grant: Optional[str] = None
    tnt_inst_id: Optional[str] = None
