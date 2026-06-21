#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayIserviceIsresourceThirdaccountModifyModel(AlipayModel):
    ext_info: Optional[str] = None
    external_acc_id: Optional[str] = None
    status: Optional[str] = None
    tnt_inst_id: Optional[str] = None
    verify_user_id: Optional[str] = None
    workstation: Optional[str] = None
