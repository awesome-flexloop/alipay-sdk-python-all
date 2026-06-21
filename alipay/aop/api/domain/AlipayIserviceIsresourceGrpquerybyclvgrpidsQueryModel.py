#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayIserviceIsresourceGrpquerybyclvgrpidsQueryModel(AlipayModel):
    clv_skill_group_ids: Optional[str] = None
    query_scene_instance: Optional[str] = None
    query_transfer_skill_groups: Optional[str] = None
    tnt_inst_id: Optional[str] = None
