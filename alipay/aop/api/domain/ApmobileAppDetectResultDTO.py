#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.ApmobileAppPermissionReportDetailDTO import ApmobileAppPermissionReportDetailDTO
from alipay.aop.api.domain.ApmobileAppPermissionReportIndexDTO import ApmobileAppPermissionReportIndexDTO
from alipay.aop.api.domain.ApmobileAppPermissionReportSdkDTO import ApmobileAppPermissionReportSdkDTO
from alipay.aop.api.domain.ApmobileAppPermissionReportSensitiveApiDTO import ApmobileAppPermissionReportSensitiveApiDTO
from alipay.aop.api.domain.ApmobileAppPermissionReportSensitiveDTO import ApmobileAppPermissionReportSensitiveDTO
from alipay.aop.api.domain.ApmobileAppPermissionReportSummaryDTO import ApmobileAppPermissionReportSummaryDTO
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class ApmobileAppDetectResultDTO(AlipayModel):
    app_permission_report_detail_dto: Optional[ApmobileAppPermissionReportDetailDTO] = None
    app_permission_report_index_dto: Optional[ApmobileAppPermissionReportIndexDTO] = None
    app_permission_report_sdk_dto: Optional[ApmobileAppPermissionReportSdkDTO] = None
    app_permission_report_sensitive_api_dto: Optional[ApmobileAppPermissionReportSensitiveApiDTO] = None
    app_permission_report_sensitive_dto: Optional[ApmobileAppPermissionReportSensitiveDTO] = None
    app_permission_report_summary_dto: Optional[ApmobileAppPermissionReportSummaryDTO] = None
