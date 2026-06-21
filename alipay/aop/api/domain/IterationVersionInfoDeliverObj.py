#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class IterationVersionInfoDeliverObj(AlipayModel):
    acceptance_use_case: Optional[str] = None
    actual_release_time: Optional[str] = None
    aone_linke: Optional[str] = None
    deploy_type: Optional[str] = None
    development_guide: Optional[str] = None
    else_info: Optional[str] = None
    eom: Optional[str] = None
    eos: Optional[str] = None
    functional_test_report: Optional[str] = None
    id: Optional[str] = None
    key_needs: Optional[str] = None
    l_2: Optional[str] = None
    l_3: Optional[str] = None
    l_3_code: Optional[str] = None
    multiplatform: Optional[str] = None
    performance_test_report: Optional[str] = None
    product_white_paper: Optional[str] = None
    release_note: Optional[str] = None
    security_white_paper: Optional[str] = None
    stamp_time: Optional[str] = None
    sys_design_specification: Optional[str] = None
    sys_installation_and_deployment_manual: Optional[str] = None
    sys_installation_package: Optional[str] = None
    sys_operation_and_maintenance_manual: Optional[str] = None
    tech_white_paper: Optional[str] = None
    user_manual: Optional[str] = None
    version_download: Optional[str] = None
    version_num: Optional[str] = None
    version_status: Optional[str] = None
    version_type: Optional[str] = None
