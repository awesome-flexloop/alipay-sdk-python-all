#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.KbdishSpecGroup import KbdishSpecGroup
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class KoubeiCateringDishSpecgroupSyncModel(AlipayModel):
    create_user: Optional[str] = None
    kbdish_spec_group: Optional[KbdishSpecGroup] = None
    syn_type: Optional[str] = None
    update_user: Optional[str] = None
